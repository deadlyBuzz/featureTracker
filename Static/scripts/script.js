console.log("javascript is running")

const userControls = document.querySelectorAll(".userButton");
const userName = document.getElementById("userLogon");

// Disable user controls if there is no user logged on.
if (userName.value == ""){
    userControls.forEach(control => {
        control.disabled = true;
    });
}
else{
    userControls.forEach(control => {
        control.disabled = false;
    });
}

const pageLabel = document.getElementById('pageID')
if (pageLabel != null){
    controls = document.querySelectorAll('.formControl');
    buttons = document.querySelectorAll('.userButton');

    controls.forEach(control => {
        control.addEventListener("change", () =>{
            buttons = document.querySelectorAll('.userButton');
            if((control.value == "")||(userName.value == "")){
                buttons.forEach(button => {
                    button.disabled = true;
                })
            }
            else{
                buttons.forEach(button => {
                    button.disabled = false;
                })
            }
        });
    });
}


