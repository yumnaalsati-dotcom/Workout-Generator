const clear = document.getElementById("clear");
const myForm = document.getElementById("myForm");

clear.addEventListener('click', () => {
    myForm.reset();
});


document.getElementById("cardio").addEventListener("click", function () {
    document.getElementById("gym").style.display = "block";
    document.getElementById("home").style.display = "block";
});

document.getElementById("gym").addEventListener("click", function () {
    document.getElementById("workout1").textContent = "lol";
});

document.getElementById("home").addEventListener("click", function() {
    document.getElementById("workout2").textContent = "kol";
});

document.getElementById("strength").addEventListener("click", function () {
    document.getElementById("gym2").style.display = "block";
    document.getElementById("home2").style.display = "block";
});

document.getElementById("gym2").addEventListener("click", function (){
    document.getElementById("workout3").textContent = "bol";
});

document.getElementById("home2").addEventListener("click", function () {
    document.getElementById("workout4").textContent = "col";
});

