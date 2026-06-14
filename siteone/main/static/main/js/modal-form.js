// Получаем модальное окно
var modal2 = document.getElementById("modalform");

// Получаем кнопку, которая открывает модальное окно
var btn2 = document.getElementById("openModaltwoBtn");

// Получаем элемент <span>, который закрывает модальное окно
var span2 = document.getElementsByClassName("close2")[0];


// Когда пользователь нажимает на кнопку, открывается модальное окно 
btn2.onclick = function() {
  modal2.style.display = "block";
}

// Когда пользователь нажимает на <span> (x), закрывается модальное окно
span2.onclick = function() {
  modal2.style.display = "none";
}

// Когда пользователь щелкает в любом месте за пределами модального окна, закрывается модальное окно
window.onclick = function(event) {
  if (event.target == modal2) {
    modal2.style.display = "none";
  }
}



