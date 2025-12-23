document.addEventListener("DOMContentLoaded", function(){
    
    const getButton = document.getElementById("change")
    
    const body = document.body

    getButton.addEventListener("click", function(){

        
        body.classList.toggle('alter')
    })

})