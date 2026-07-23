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
    document.getElementById("workout1").textContent = "1. Treadmill Sprints: sets: 5 reps: 2 mins";
    document.getElementById("workout5").textContent = "2. Rowing Machine intervals: sets: 5 reps: 500m";
    document.getElementById("workout6").textContent = "3. Stairmaster: sets: 1 reps: 30 mins";
});

document.getElementById("home").addEventListener("click", function() {
    document.getElementById("workout2").textContent = "1. Jumping Jacks: sets: 5 reps: 2 mins";
    document.getElementById("workout7").textContent = "2. Burpees: sets: 3 reps: 500m";
    document.getElementById("workout8").textContent = "3. High knees: sets: 3 reps: 1 min";
});

document.getElementById("strength").addEventListener("click", function () {
    document.getElementById("gym2").style.display = "block";
    document.getElementById("home2").style.display = "block";
});

document.getElementById("gym2").addEventListener("click", function (){
    document.getElementById("workout3").textContent = "1. Barbell squats: sets: 4 reps: 8-10";
    document.getElementById("workout9").textContent = "2. Bench press: sets: 4 reps: 8-10";
    document.getElementById("workout10").textContent = "3. Deadlifts: sets: 3 reps: 5";
});

document.getElementById("home2").addEventListener("click", function () {
    document.getElementById("workout4").textContent = "1. Push ups: sets: 4 reps: 15-20";
    document.getElementById("workout12").textContent = "2. Bodyweight Squats: sets: 4 reps: 15-20";
    document.getElementById("workout13").textContent = "3. Pike Push-Ups: sets: 3 reps: 10";
});

