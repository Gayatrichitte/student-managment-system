function login() {

    // Get username and password
    let username = document.getElementById("username").value;
    let password = document.getElementById("password").value;

    // Check login details
    if (username == "admin" && password == "1234") {

        alert("🎉 Login Successful!");

        // Hide login page
        document.getElementById("loginPage").style.display = "none";

        // Show dashboard
        document.getElementById("dashboardPage").style.display = "block";
    }

    else {

        alert("❌ Invalid Username or Password");

    }
}


// Logout Function
function logout() {

    let choice = confirm("Do you really want to Logout?");
    if(choice){
        alert("Logged Out Successfully!");
        window.location.href="/";
    }
}
function logout(){

    let choice = confirm("Do you want to Logout?");

    if(choice){

        alert("Logged Out Successfully!");

        window.location.href="/";

    }

}

function updateTime(){

    let today = new Date();

    document.getElementById("date").innerHTML =
        today.toDateString();

    document.getElementById("time").innerHTML =
        today.toLocaleTimeString();

}

setInterval(updateTime,1000);

updateTime();

// Dashboard Buttons

document.addEventListener("DOMContentLoaded", function(){

    let buttons = document.querySelectorAll("#dashboardPage button");

    buttons.forEach(function(button){

        if(button.innerHTML != "Logout"){

            button.addEventListener("click", function(){

                alert(button.innerHTML + " page will be developed soon.");

            });

        }

    });

});