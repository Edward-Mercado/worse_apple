const API_URL = "https://script.google.com/macros/s/AKfycbyIw1gC3rvANYWzLF2PgsmvSdqwqVQivOKQK9Zxhb8y-dOYcSyfxH1HHxByP_graI1S/exec"

async function getWord(word) {
    const response = await fetch(
        `${API_URL}?word=${encodeURIComponent(word)}`
    );

    const data = await response.json();
    console.log(data);
    return data;
}

getWord("computer");