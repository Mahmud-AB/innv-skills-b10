let OFFSET = 0;
const LIMIT = 1;
let SEARCH_QUERY = "";

function handle_search(event){
    SEARCH_QUERY = document.getElementById('search').value
    console.log(SEARCH_QUERY)
    api_handler()
}

function handle_next(){
    OFFSET += LIMIT
    api_handler()
}
function handle_prev(){
    OFFSET -= LIMIT
    if (OFFSET < 0){
        OFFSET = 0
    }
    api_handler()
}

async function api_handler(){
    const url = `/product/api/?offset=${OFFSET}&limit=${LIMIT}&search=${SEARCH_QUERY}`
    const response = await fetch(url)
    const data_obj = await response.json()

    console.log(data_obj)
    product_container = document.getElementById('product_container')
    product_container.innerHTML = ''
    var new_string = ""
    console.log(data_obj.data.length)
    for (let index = 0; index < data_obj.data.length; index++){
        prod = data_obj.data[index]
        console.log("prod")
        console.log(prod)
        new_string += `
            <div class="mr-2 w-full max-w-sm bg-white p-6 border border-default rounded-base shadow-xs">
            ${prod.discounted_price > 0 ?`
                <span class="mb-4 text-xs text-left text-white font-extrabold text-heading bg-red-500 border border-2">${prod.discount_percenteage}% OFF</span>
            `:``
            }
            <img class="rounded-base mb-6 w-48 h-48 object-center" src="${prod.image_url}" alt="product image" />
            <div>
                <a href="#">
                    <h5 class="text-xl text-heading font-semibold tracking-tight">${prod.name}</h5>
                </a>
                <div class="flex items-center justify-between mt-6">
                    <span class="text-3xl font-extrabold text-heading">${prod.discounted_price}</span>
                    <span class="text-3xl font-extrabold text-heading line-through decoration-red-500">${prod.retail_price}</span>
                </div>
            </div>
        </div>
    ` 
    }
    product_container.innerHTML += new_string

}

