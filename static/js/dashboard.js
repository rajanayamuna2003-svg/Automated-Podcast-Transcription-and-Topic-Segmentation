// ------------------------------
// Elements
// ------------------------------

const dropArea = document.getElementById("dropArea");
const fileInput = document.getElementById("audioFile");
const fileName = document.getElementById("fileName");
const audioPreview = document.getElementById("audioPreview");
const uploadForm = document.getElementById("uploadForm");
const processBtn = document.getElementById("processBtn");
const progressBar = document.getElementById("progressBar");

// ------------------------------
// Browse File
// ------------------------------

fileInput.addEventListener("change", function () {

    displayFile(this.files[0]);

});

// ------------------------------
// Drag Events
// ------------------------------

dropArea.addEventListener("dragover", function (e) {

    e.preventDefault();

    dropArea.classList.add("dragover");

});

dropArea.addEventListener("dragleave", function () {

    dropArea.classList.remove("dragover");

});

dropArea.addEventListener("drop", function (e) {

    e.preventDefault();

    dropArea.classList.remove("dragover");

    const files = e.dataTransfer.files;

    if (files.length > 0) {

        fileInput.files = files;

        displayFile(files[0]);

    }

});

// ------------------------------
// Display File
// ------------------------------

function displayFile(file) {

    if (!file) return;

    const extension = file.name.split(".").pop().toLowerCase();

if (!["mp3", "wav", "m4a"].includes(extension)) {
    alert("Please upload MP3, WAV or M4A audio.");
    fileInput.value = "";
    return;
}

    fileName.innerHTML =
        "<strong>Selected File:</strong> " + file.name;

    const url = URL.createObjectURL(file);

    audioPreview.src = url;

    audioPreview.style.display = "block";

}

// ------------------------------
// Progress Animation
// ------------------------------

uploadForm.addEventListener("submit", function () {

    processBtn.disabled = true;

    processBtn.innerHTML =
        '<i class="fa-solid fa-spinner fa-spin"></i> Processing Podcast...';

    let width = 0;

    const progress = setInterval(function () {

        if (width >= 95) {

            clearInterval(progress);

        } else {

            width++;

            progressBar.style.width = width + "%";

        }

    }, 60);

});

// ------------------------------
// Drag Click Support
// ------------------------------

dropArea.addEventListener("click", function () {

    fileInput.click();

});