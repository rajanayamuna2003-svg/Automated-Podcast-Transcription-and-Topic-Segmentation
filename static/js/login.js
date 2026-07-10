// ------------------------------
// Show / Hide Password
// ------------------------------

const password = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");

if (togglePassword) {

    togglePassword.addEventListener("click", function () {

        if (password.type === "password") {

            password.type = "text";

            this.innerHTML = '<i class="fa-solid fa-eye-slash"></i>';

        } else {

            password.type = "password";

            this.innerHTML = '<i class="fa-solid fa-eye"></i>';

        }

    });

}


// ------------------------------
// Login Button Loading Animation
// ------------------------------

const loginForm = document.querySelector("form");

const loginButton = document.querySelector("button");

if (loginForm) {

    loginForm.addEventListener("submit", function () {

        loginButton.disabled = true;

        loginButton.innerHTML =
            '<i class="fa-solid fa-spinner fa-spin"></i> Logging In...';

    });

}


// ------------------------------
// Input Animation
// ------------------------------

const inputs = document.querySelectorAll("input");

inputs.forEach(function(input){

    input.addEventListener("focus",function(){

        this.style.boxShadow="0 0 10px rgba(79,70,229,.5)";

    });

    input.addEventListener("blur",function(){

        this.style.boxShadow="none";

    });

});


// ------------------------------
// Enter Key Support
// ------------------------------

document.addEventListener("keypress",function(event){

    if(event.key==="Enter"){

        loginForm.submit();

    }

});


// ------------------------------
// Welcome Animation
// ------------------------------

window.addEventListener("load",function(){

    document.querySelector(".login-card").style.opacity="1";

});