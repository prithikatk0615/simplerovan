import {
    BrowserRouter,
    Routes,
    Route
} from "react-router-dom";

import Login from "./pages/Login";
import AdminDashboard from "./pages/AdminDashboard";
import StudentDashboard from "./pages/StudentDashboard";
import Attendance from "./pages/Attendance";
import Results from "./pages/Results";
import Profile from "./pages/Profile";

import "./App.css";


function App() {

    return (
        <BrowserRouter>

            <Routes>

                {/* Login */}
                <Route
                    path="/"
                    element={<Login />}
                />

                {/* Admin */}
                <Route
                    path="/admin"
                    element={<AdminDashboard />}
                />

                {/* Student */}
                <Route
                    path="/student"
                    element={<StudentDashboard />}
                />

                {/* Student Features */}
                <Route
                    path="/attendance"
                    element={<Attendance />}
                />

                <Route
                    path="/results"
                    element={<Results />}
                />

                <Route
                    path="/profile"
                    element={<Profile />}
                />

            </Routes>

        </BrowserRouter>
    );
}

export default App;