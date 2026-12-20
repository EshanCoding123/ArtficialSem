import {Navigate} from "react-router-dom"
import {jwtDecode} from "jwt-decode"
import api from "../api"
import {REFRESH_TOKEN,ACCESS_TOKEN} from "../constants"

//prevents a user from accessing a route theyre not allowed to access on the frontend
function ProtectedRoute({children}){
    const [isAuthorized,setIsAuthorized]=useState(null) 

    const refreshToken = async () => {
        //must write
    }

    const auth = async() => {
        //must write
    }
    if(isAuthorized===null){
        return <div>Loading...</div>
    }
    return isAuthorized?children:<Navigate to="/login"/>
    //returns children, otherwise navigates automatically to login page.
}