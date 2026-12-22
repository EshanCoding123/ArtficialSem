import Form from "../components/Form"

function Login(){
    return (
        <main className="auth-page">
            <Form route="/api/token/" method="login" />
        </main>
    )
}

export default Login
