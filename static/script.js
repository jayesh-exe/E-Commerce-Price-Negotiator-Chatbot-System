// Get all images and navigation buttons
const images = document.querySelectorAll('.image-swiper img');
const leftArrow = document.querySelector('.left-arrow');
const rightArrow = document.querySelector('.right-arrow');
let currentIndex = 0;

// Function to show the next image
function showNextImage() {
  images[currentIndex].classList.remove('active');
  currentIndex = (currentIndex + 1) % images.length;
  images[currentIndex].classList.add('active');
}

// Function to show the previous image
function showPreviousImage() {
  images[currentIndex].classList.remove('active');
  currentIndex = (currentIndex - 1 + images.length) % images.length;
  images[currentIndex].classList.add('active');
}

// Set interval to automatically change images every 4 seconds
const autoChange = setInterval(showNextImage, 2000);

// Add event listeners for navigation buttons
leftArrow.addEventListener('click', () => {
  clearInterval(autoChange); // Stop automatic changing on manual interaction
  showPreviousImage();
});

rightArrow.addEventListener('click', () => {
  clearInterval(autoChange); // Stop automatic changing on manual interaction
  showNextImage();
});

// Initialize the first image as active
images[currentIndex].classList.add('active');
