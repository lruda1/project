const form = document.getElementById('bookForm');
const booksDiv = document.getElementById('books');
const filter = document.getElementById('categoryFilter');

function loadBooks(category = "all") {
    if (!booksDiv) return;

    fetch(`/api/books?category=${category}`)
        .then(res => res.json())
        .then(data => {
            booksDiv.innerHTML = '';

            data.forEach(book => {
                booksDiv.innerHTML += `
    <div class="book-card">

        ${
            book.image
                ? `<img src="/static/uploads/${book.image}" width="150">`
                : `<div class="no-image">
                        <i class="fa-solid fa-image"></i>
                        Brak obrazu
                   </div>`
        }

        <h3>${book.title}</h3>

        <p>
            <i class="fa-solid fa-user"></i>
            ${book.author}
        </p>

        <p>
            <i class="fa-solid fa-tags"></i>
            ${book.category || "Brak kategorii"}
        </p>

        <p>
            <i class="fa-solid fa-calendar"></i>
            ${book.year || "Brak roku"}
        </p>

        <a class="details-btn" href="/book/${book.id}">
            <i class="fa-solid fa-circle-info"></i>
            Szczegóły
        </a>

    </div>
`;
            });
        });
}

const searchInput = document.getElementById('search');

if (searchInput) {
    searchInput.addEventListener('input', function () {
        const query = this.value;

        fetch(`/api/books/search?q=${query}`)
            .then(res => res.json())
            .then(data => {
                booksDiv.innerHTML = '';

                data.forEach(book => {
                    booksDiv.innerHTML += `
    <div class="book-card">

        ${
            book.image
                ? `<img src="/static/uploads/${book.image}" width="150">`
                : `<div class="no-image">
                        <i class="fa-solid fa-image"></i>
                        Brak obrazu
                   </div>`
        }

        <h3>${book.title}</h3>

        <p>
            <i class="fa-solid fa-user"></i>
            ${book.author}
        </p>

        <p>
            <i class="fa-solid fa-tags"></i>
            ${book.category || "Brak kategorii"}
        </p>

        <p>
            <i class="fa-solid fa-calendar"></i>
            ${book.year || "Brak roku"}
        </p>

        <a class="details-btn" href="/book/${book.id}">
            <i class="fa-solid fa-circle-info"></i>
            Szczegóły
        </a>

    </div>
`;
                });
            });
    });
}

// form (bez zmian)
if (form) {
    form.addEventListener('submit', e => {
        e.preventDefault();

        const formData = new FormData();

        formData.append('title', document.getElementById('title').value);
        formData.append('author', document.getElementById('author').value);
        formData.append('description', document.getElementById('description').value);
        formData.append('category', document.getElementById('category').value);
        formData.append('year', document.getElementById('year').value);

        const imageFile = document.getElementById('image').files[0];
        if (imageFile) formData.append('image', imageFile);

        fetch('/api/books', {
            method: 'POST',
            body: formData
        }).then(() => {
            window.location.href = "/";
        });
    });
}

if (filter) {
    filter.addEventListener('change', function () {
        loadBooks(this.value);
    });
}

loadBooks();