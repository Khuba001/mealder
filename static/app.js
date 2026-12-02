btns = document.querySelectorAll('.btn-option')

btns.forEach((el) =>{
el.addEventListener("click", function(e){
        e.currentTarget.classList.toggle('active')

}
)
} )

