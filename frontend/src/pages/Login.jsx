import { useState } from "react";
import { useNavigate } from "react-router-dom";

import API from "../services/api";


function Login() {

    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");

    const [error, setError] = useState("");

    const navigate = useNavigate();


    const handleLogin = async (e) => {

        e.preventDefault();

        setError("");


        if (!username || !password) {

            setError("Please enter username and password");

            return;
        }


        try {

            const response = await API.post(
                "/auth/login",
                null,
                {
                    params: {
                        username: username,
                        password: password
                    }
                }
            );


            const user = response.data;


            // Save login information
            localStorage.setItem(
                "user",
                JSON.stringify(user)
            );


            // Redirect based on role
            if (user.role === "admin") {

                navigate("/admin");

            } else if (user.role === "student") {

                navigate("/student");

            } else {

                setError("Invalid user role");
            }


        } catch (error) {

            if (error.response) {

                setError(
                    error.response.data.detail
                );

            } else {

                setError(
                    "Unable to connect to server"
                );
            }
        }
    };


    return (

        <div className="login-container">

            <div className="login-box">

                <h1>
                    TKP College of Engineering
                    and Technology
                </h1>


                <h2>
                    Login
                </h2>


                <form onSubmit={handleLogin}>

                    <label>
                        Username
                    </label>

                    <input
                        type="text"
                        placeholder="Enter username"
                        value={username}
                        onChange={(e) =>
                            setUsername(e.target.value)
                        }
                    />


                    <label>
                        Password
                    </label>

                    <input
                        type="password"
                        placeholder="Enter password"
                        value={password}
                        onChange={(e) =>
                            setPassword(e.target.value)
                        }
                    />


                    {error && (

                        <p className="error">
                            {error}
                        </p>

                    )}


                    <button type="submit">
                        Login
                    </button>

                </form>

            </div>

        </div>
    );
}


export default Login;