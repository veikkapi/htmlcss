'use strict';

const form = document.querySelector('#search-form');
const input = document.querySelector('#query');
const results = document.querySelector('#results');

form.addEventListener('submit', async function (evt) {
  evt.preventDefault();
  const value = input.value;

  try {
    const response = await fetch(`https://api.tvmaze.com/search/shows?q=${value}`);
    const tvShows = await response.json();

    results.innerHTML = ''; // tyhjennetään vanhat tulokset

    for (const tvShow of tvShows) {
      const article = document.createElement('article');

      const h2 = document.createElement('h2');
      h2.innerText = tvShow.show.name;

      const a = document.createElement('a');
      a.href = tvShow.show.url;
      a.target = '_blank';
      a.innerText = 'Lisätietoja';

      const img = document.createElement('img');
      img.src = tvShow.show.image?.medium;
      img.alt = tvShow.show.name;

      const div = document.createElement('div');
      div.innerHTML = tvShow.show.summary;

      article.append(h2, a, img, div);
      results.append(article);
    }
  } catch (error) {
    console.log(error.message);
  }
});