var modal3 = document.getElementById("dalform");

// Получаем кнопку, которая открывает модальное окно
var btn3 = document.getElementById("openModalthreeBtn");

// Получаем элемент <span>, который закрывает модальное окно
var span3 = document.getElementsByClassName("close3")[0];


// Когда пользователь нажимает на кнопку, открывается модальное окно
btn3.onclick = function() {
  modal3.style.display = "block";
}

// Когда пользователь нажимает на <span> (x), закрывается модальное окно
span3.onclick = function() {
  modal3.style.display = "none";
}

// Когда пользователь щелкает в любом месте за пределами модального окна, закрывается модальное окно
window.onclick = function(event) {
  if (event.target == modal3) {
    modal3.style.display = "none";
  }
}