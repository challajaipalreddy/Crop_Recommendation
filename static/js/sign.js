// Simplified and reliable gesture control system
// Features: clear gesture detection, better debugging, reliable controls

const constraints = { 
  video: { 
    width: 640, 
    height: 480,
    facingMode: 'user'
  } 
};
const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const gestureEl = document.getElementById('gesture');
const actionEl = document.getElementById('action');
const confEl = document.getElementById('conf');
const paramList = document.getElementById('paramList');
const saveBtn = document.getElementById('saveBtn');
const activeSelect = document.getElementById('activeSelect');
const statusIndicator = document.getElementById('statusIndicator');
const testBtn = document.getElementById('testBtn');

canvas.width = 640;
canvas.height = 480;

// Parameters with ranges for clamping
const ranges = {
  Nitrogen: { min: 0, max: 140, step: 1.0 },
  Phosporus: { min: 5, max: 145, step: 1.0 },
  Potassium: { min: 5, max: 205, step: 1.0 },
  Temperature: { min: 8.8, max: 43.7, step: 0.5 },
  Humidity: { min: 14.3, max: 100, step: 1.0 },
  Ph: { min: 3.5, max: 10, step: 0.1 },
  Rainfall: { min: 20.2, max: 300, step: 1.0 }
};

const values = {
  Nitrogen: 50,
  Phosporus: 50,
  Potassium: 50,
  Temperature: 25,
  Humidity: 60,
  Ph: 7,
  Rainfall: 100
};

// Control state
let isInputActive = true;
let lastGestureTime = 0;
let lastGestureName = '';
let gestureCount = 0;
let lastFistTime = 0;
let waitingForOpenPalm = false;

function clamp(val, min, max) { return Math.max(min, Math.min(max, val)); }

function renderValues() {
  for (const key of Object.keys(values)) {
    const el = document.getElementById(`${key}Val`);
    if (el) el.textContent = String(values[key].toFixed(1));
  }
}

// Click to set active
paramList.addEventListener('click', (e) => {
  const tile = e.target.closest('.param');
  if (!tile) return;
  const key = tile.getAttribute('data-key');
  activeSelect.value = key;
  console.log('Active parameter:', key);
});

// Save to localStorage so the main form can prefill
saveBtn.addEventListener('click', () => {
  localStorage.setItem('csr_sign_values', JSON.stringify(values));
  saveBtn.classList.add('disabled');
  saveBtn.textContent = 'Saved! Go back to form';
  console.log('Values saved:', values);
});

// Test button to manually switch parameters
testBtn.addEventListener('click', () => {
  const keys = Object.keys(values);
  const currentKey = activeSelect.value;
  const idx = keys.indexOf(currentKey);
  const next = keys[(idx + 1) % keys.length];
  activeSelect.value = next;
  console.log(`Manual switch: ${currentKey} -> ${next}`);
  gestureEl.textContent = `Manual: Switched to ${next}`;
});

renderValues();

// Load MediaPipe Hands via CDN
const handsScript = document.createElement('script');
handsScript.src = 'https://cdn.jsdelivr.net/npm/@mediapipe/hands/hands.min.js';
document.head.appendChild(handsScript);

const camScript = document.createElement('script');
camScript.src = 'https://cdn.jsdelivr.net/npm/@mediapipe/camera_utils/camera_utils.js';
document.head.appendChild(camScript);

let hands, camera;

function startCamera() {
  navigator.mediaDevices.getUserMedia(constraints).then((stream) => {
    video.srcObject = stream;
    console.log('Camera started successfully');
  }).catch((err) => {
    console.error('Camera error', err);
    gestureEl.textContent = 'Gesture: Camera access denied';
    actionEl.textContent = 'Action: Please allow camera access';
  });
}

function countExtendedFingers(landmarks) {
  // Count how many fingers are extended (above wrist)
  const wrist = landmarks[0];
  const fingerTips = [8, 12, 16, 20]; // Index, middle, ring, pinky tips
  const thumbTip = landmarks[4];
  
  let extendedCount = 0;
  
  // Check each finger
  for (let i = 0; i < fingerTips.length; i++) {
    const tip = landmarks[fingerTips[i]];
    const pip = landmarks[fingerTips[i] - 1]; // PIP joint
    
    // Finger is extended if tip is above PIP joint
    if (tip.y < pip.y) {
      extendedCount++;
    }
  }
  
  // Check thumb (simplified)
  const thumbIp = landmarks[3];
  const isThumbExtended = thumbTip.y < thumbIp.y;
  
  return { extendedCount, isThumbExtended };
}

function detectGesture(landmarks) {
  const { extendedCount, isThumbExtended } = countExtendedFingers(landmarks);
  
  // Calculate distances for pinch detection
  const thumbTip = landmarks[4];
  const indexTip = landmarks[8];
  const pinchDistance = Math.hypot(thumbTip.x - indexTip.x, thumbTip.y - indexTip.y);
  
  console.log(`Fingers: ${extendedCount}, Thumb: ${isThumbExtended ? 'extended' : 'closed'}, Pinch: ${pinchDistance.toFixed(3)}`);
  
  // Gesture detection logic - simplified for better control
  if (pinchDistance < 0.04) { // Pinch detection
    return { name: 'pinch', conf: 0.9 };
  } else if (extendedCount === 0) { // Fist (closed hand)
    return { name: 'fist', conf: 0.8 };
  } else if (extendedCount >= 4) { // Open palm (4+ fingers)
    return { name: 'open_palm', conf: 0.8 };
  } else if (extendedCount === 1 && isThumbExtended) { // Thumb up
    return { name: 'thumb_up', conf: 0.7 };
  } else if (extendedCount === 1 && !isThumbExtended) { // Point
    return { name: 'point', conf: 0.7 };
  } else {
    return { name: 'unknown', conf: 0.3 };
  }
}

function drawLandmarks(landmarks, handIndex = 0) {
  const colors = ['#60a5fa', '#fbbf24']; // Blue for hand 0, yellow for hand 1
  const color = colors[handIndex % colors.length];
  
  ctx.strokeStyle = color;
  ctx.lineWidth = 2;
  ctx.fillStyle = color;
  
  // Draw hand connections
  const connections = [
    [0,1], [1,2], [2,3], [3,4], // thumb
    [0,5], [5,6], [6,7], [7,8], // index
    [0,9], [9,10], [10,11], [11,12], // middle
    [0,13], [13,14], [14,15], [15,16], // ring
    [0,17], [17,18], [18,19], [19,20] // pinky
  ];
  
  for (const [start, end] of connections) {
    const startPoint = landmarks[start];
    const endPoint = landmarks[end];
    ctx.beginPath();
    ctx.moveTo(startPoint.x * canvas.width, startPoint.y * canvas.height);
    ctx.lineTo(endPoint.x * canvas.width, endPoint.y * canvas.height);
    ctx.stroke();
  }
  
  // Draw landmarks
  for (const lm of landmarks) {
    const x = lm.x * canvas.width;
    const y = lm.y * canvas.height;
    ctx.beginPath();
    ctx.arc(x, y, 3, 0, Math.PI * 2);
    ctx.fill();
  }
  
  // Highlight thumb tip
  const thumbTip = landmarks[4];
  const x = thumbTip.x * canvas.width;
  const y = thumbTip.y * canvas.height;
  ctx.fillStyle = '#ef4444';
  ctx.beginPath();
  ctx.arc(x, y, 6, 0, Math.PI * 2);
  ctx.fill();
}

function handleGesture(gesture, handIndex) {
  const key = activeSelect.value;
  const { min, max, step } = ranges[key];
  let action = '-';
  
  const now = performance.now();
  
  // Rate limiting and gesture stability
  if (now - lastGestureTime < 300) return; // Slower rate limit
  if (gesture.name === lastGestureName) {
    gestureCount++;
    if (gestureCount < 3) return; // Need 3 consecutive frames
  } else {
    gestureCount = 1;
  }
  
  lastGestureTime = now;
  lastGestureName = gesture.name;
  
  console.log(`Hand ${handIndex}: ${gesture.name} (confidence: ${gesture.conf.toFixed(2)})`);
  
  if (!isInputActive) {
    if (gesture.name === 'fist') {
      isInputActive = true;
      action = 'resume input';
      if (statusIndicator) {
        statusIndicator.textContent = 'Active';
        statusIndicator.className = 'badge bg-success';
      }
    } else {
      actionEl.textContent = 'Action: Input paused (make fist to resume)';
      return;
    }
  } else {
    // Handle different gestures
    switch (gesture.name) {
      case 'pinch':
        values[key] = clamp(values[key] + step, min, max);
        action = 'increase';
        console.log(`INCREASED ${key} to ${values[key]}`);
        break;
      case 'thumb_up':
        values[key] = clamp(values[key] - step, min, max);
        action = 'decrease';
        console.log(`DECREASED ${key} to ${values[key]}`);
        break;
      case 'fist':
        // Start the sequence: fist then open palm
        lastFistTime = now;
        waitingForOpenPalm = true;
        action = 'fist detected - now open palm to switch';
        console.log('FIST detected - waiting for open palm');
        break;
      case 'open_palm':
        if (waitingForOpenPalm && (now - lastFistTime) < 3000) { // Within 3 seconds
          // Complete the sequence: fist -> open palm
          const keys = Object.keys(values);
          const idx = keys.indexOf(key);
          const next = keys[(idx + 1) % keys.length];
          activeSelect.value = next;
          action = `switched from ${key} to ${next}`;
          waitingForOpenPalm = false;
          console.log(`SEQUENCE COMPLETE: switched from ${key} to ${next}`);
        } else {
          // Just open palm without fist first
          action = 'open palm (make fist first to switch)';
        }
        break;
      default:
        action = 'no action';
        console.log(`Unknown gesture: ${gesture.name}`);
    }
  }
  
  gestureEl.textContent = `Gesture: ${gesture.name} (${handIndex === 0 ? 'Left' : 'Right'} hand)`;
  actionEl.textContent = `Action: ${action}`;
  confEl.textContent = `Conf: ${gesture.conf.toFixed(2)}`;
  renderValues();
}

function onResults(results) {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  
  if (!results.multiHandLandmarks || results.multiHandLandmarks.length === 0) {
    gestureEl.textContent = 'Gesture: No hands detected';
    actionEl.textContent = 'Action: -';
    confEl.textContent = 'Conf: -';
    gestureCount = 0;
    return;
  }
  
  // Process each detected hand
  results.multiHandLandmarks.forEach((landmarks, handIndex) => {
    drawLandmarks(landmarks, handIndex);
    const gesture = detectGesture(landmarks);
    handleGesture(gesture, handIndex);
  });
}

function initHands() {
  // eslint-disable-next-line no-undef
  hands = new Hands({ 
    locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}` 
  });
  hands.setOptions({
    maxNumHands: 2, // Detect both hands
    modelComplexity: 1, // Higher accuracy
    minDetectionConfidence: 0.6,
    minTrackingConfidence: 0.5
  });
  hands.onResults(onResults);

  // eslint-disable-next-line no-undef
  camera = new Camera(video, {
    onFrame: async () => {
      await hands.send({ image: video });
    },
    width: 640,
    height: 480
  });
  camera.start();
}

Promise.all([
  new Promise((res) => handsScript.onload = res),
  new Promise((res) => camScript.onload = res)
]).then(() => {
  startCamera();
  initHands();
});

