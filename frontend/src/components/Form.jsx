import {useState} from 'react'
import api from "../api"
import {useNavigate} from "react-router-dom"
import {ACCESS_TOKEN,REFRESH_TOKEN} from "../constants"
import "./Form.css"
import personIcon from "../assets/person.png"
import passwordIcon from "../assets/password.png"

function Form({route,method}){
    //route -> where to go when form is submitted
    //method -> registering or logging in
    const [username,setUsername]=useState("")
    const [password,setPassword]=useState("")
    const [loading,setLoading]=useState(false)
    const [error,setError]=useState("")
    const navigate = useNavigate()
    
    const name=method==="login"?"Login":"Register"
    //if method is login, make the title login, otherwise make it for registration

    const handleSubmit = async (e)=>{
        e.preventDefault() //prevents from submitting the form
        setLoading(true)
        setError("")

        try{
            const res = await api.post(route,{username,password})
            if(method==="login"){
                localStorage.setItem(ACCESS_TOKEN,res.data.access)
                localStorage.setItem(REFRESH_TOKEN,res.data.refresh)
                navigate("/")
            }else{
                navigate("/login") 
            }
        }catch(error){
            setError("We couldn't complete that request. Check your details and try again.")
        }finally{
            setLoading(false)
        }
    }

    return (
        <form onSubmit={handleSubmit} className="form-container">
            <p className="form-eyebrow">ARTIFICIALSEM</p>
            <h1>{name === "Login" ? "Welcome back!" : "Create your account"}</h1>
            <p className="form-subtitle">
                {name === "Login"
                    ? "What's your next move? Let's login first."
                    : "Begin the journey with us."}
            </p>

            <label className="form-field">
                <span>Username</span>
                <span className="form-input-wrap">
                    <img src={personIcon} alt="" className="form-input-icon" />
                    <input
                        className="form-input"
                        type="text"
                        value={username}
                        onChange={(e)=>setUsername(e.target.value)}
                        placeholder="Enter your username"
                        autoComplete="username"
                        required
                    />
                </span>
            </label>

            <label className="form-field">
                <span>Password</span>
                <span className="form-input-wrap">
                    <img src={passwordIcon} alt="" className="form-input-icon" />
                    <input
                        className="form-input"
                        type="password"
                        value={password}
                        onChange={(e)=>setPassword(e.target.value)}
                        placeholder="Enter your password"
                        autoComplete={method === "login" ? "current-password" : "new-password"}
                        required
                    />
                </span>
            </label>

            {error && <p className="form-error" role="alert">{error}</p>}

            <button className="form-button" type="submit" disabled={loading}>
                {loading ? "Please wait…" : name}
                <span aria-hidden="true">→</span>
            </button>
        </form>
    )
}

export default Form
