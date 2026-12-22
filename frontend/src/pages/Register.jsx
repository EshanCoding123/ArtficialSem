import Form from "../components/Form"

function Register(){
    return (
        <main className="auth-page">
            <Form route="/api/user/register/" method="register" />
        </main>
    )
}

export default Register
