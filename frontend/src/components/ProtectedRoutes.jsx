import {Navigate} from "react-router-dom"
import {jwtDecode} from "jwt-decode"
import api from "../api"
import {REFRESH_TOKEN,ACCESS_TOKEN} from "../constants"
import {useState,useEffect} from "react";

//prevents a user from accessing a route theyre not allowed to access on the frontend

//token flow:
//load protected route -> call auth function, see if token exists
//if token exists -> authorized is true, and user can enter route
//if token is expired -> refreshes token, and as soon as the token is refreshed and authorized is true, the route can be accessed.
//if unable to access route or unauthorized, go back to login page.
function ProtectedRoute({children}){
    const [isAuthorized,setIsAuthorized]=useState(null) 

    useEffect(()=>{
        auth().catch(()=>setIsAuthorized(false))


    },[])
    const refreshToken = async () => {
        //must write
        const refreshToken=localStorage.getItem(REFRESH_TOKEN)
        try{
            const res=await api.post("/api/token/refresh/",{refresh:refreshToken})
            if(res.status===200){
                localStorage.setItem(ACCESS_TOKEN,res.data.access)
                setIsAuthorized(true)
            }else{
                setIsAuthorized(false)
            }
        }catch(error){
            console.log(error)
            setIsAuthorized(false)
        }
    }

    const auth = async() => {
        const token = localStorage.getItem(ACCESS_TOKEN)
        if(!token){
            setIsAuthorized(false)
            return
        }
        const decoded=jwtDecode(token)
        const tokenExpiration=decoded.exp
        const now=Date.now()/1000 //date in seconds
        if(tokenExpiration<now){
            await refreshToken()
        }else{
            setIsAuthorized(true)
        }
    }
    if(isAuthorized===null){
        return <div>Loading...</div>
    }
    return isAuthorized?children:<Navigate to="/login"/>
    //returns children, otherwise navigates automatically to login page.
}

export default ProtectedRoute
