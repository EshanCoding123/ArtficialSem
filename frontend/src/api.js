//interceptor that intercepts any requests sent and automatically adds the correct header
import axios from "axios"
import {ACCESS_TOKEN} from "./constants"

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL
//making the default url for the API as a .env so it is easier
})

api.interceptors.request.use(

    (config)=>{
        const token=localStorage.getItem(ACCESS_TOKEN)
        if (token){
            config.headers.Authorization=`Bearer ${token}`
        }
        return config
    },
    (error)=>{
        return Promise.reject(error)
    }
)

export default api
//fetching authorization token from local storage
