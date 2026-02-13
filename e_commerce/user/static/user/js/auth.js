function checkDuplicate(email){
    var url = `/user/check-duplicate/?email=${email}`;
    $.ajax(
        {
            url:url,
            type:"GET",
            success:function(response){
                if(response.status == 200){
                    document.getElementById('email_error').classList.add('hidden')
                }
                else{
                    document.getElementById('email_error').classList.remove('hidden')
                }
            },
            error:function(error){
                console.log("error")
            }
        }
    )
}