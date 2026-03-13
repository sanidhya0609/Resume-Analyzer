document.addEventListener('DOMContentLoaded', () => {
    // --- Upload Form Logic ---
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('resumeInput');
    const fileInfo = document.getElementById('fileInfo');
    const fileName = document.getElementById('fileName');
    const submitBtn = document.getElementById('submitBtn');
    const uploadForm = document.getElementById('uploadForm');
    const loadingOverlay = document.getElementById('loadingOverlay');

    if (dropZone && fileInput) {
        // Prevent default drag behaviors
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, preventDefaults, false);
            document.body.addEventListener(eventName, preventDefaults, false);
        });

        // Highlight drop zone when item is dragged over it
        ['dragenter', 'dragover'].forEach(eventName => {
            dropZone.addEventListener(eventName, highlight, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, unhighlight, false);
        });

        // Handle dropped files
        dropZone.addEventListener('drop', handleDrop, false);

        // Handle selected files
        fileInput.addEventListener('change', function() {
            handleFiles(this.files);
        });

        // Show loading state on form submit
        if (uploadForm) {
            uploadForm.addEventListener('submit', (e) => {
                if (fileInput.files.length > 0) {
                    loadingOverlay.classList.remove('d-none');
                    submitBtn.disabled = true;
                    submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Processing...';
                }
            });
        }
    }

    // Handlers
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    function highlight(e) {
        dropZone.classList.add('dragover');
    }

    function unhighlight(e) {
        dropZone.classList.remove('dragover');
    }

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        
        // Manually assign to input files
        if (files && files.length) {
            // DataTransfer is restricted in assigning to FileList directly in some browsers
            // A common workaround is to use the first file
            const newFile = files[0];
            
            // Check extension
            const ext = newFile.name.split('.').pop().toLowerCase();
            if (ext !== 'pdf' && ext !== 'docx') {
                alert("Please upload a PDF or DOCX file.");
                return;
            }

            // Create a new FileList containing the dropped file
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(newFile);
            fileInput.files = dataTransfer.files;

            handleFiles(fileInput.files);
        }
    }

    function handleFiles(files) {
        if (files.length > 0) {
            const file = files[0];
            const fileSizeInfo = (file.size / 1024 / 1024).toFixed(2);
            
            if (file.size > 5 * 1024 * 1024) {
                alert("File is too large. Maximum size is 5MB.");
                fileInput.value = ""; // Clear
                return;
            }

            fileName.textContent = `${file.name} (${fileSizeInfo} MB)`;
            fileInfo.classList.remove('d-none');
            submitBtn.disabled = false;
        } else {
            fileInfo.classList.add('d-none');
            submitBtn.disabled = true;
        }
    }
});
