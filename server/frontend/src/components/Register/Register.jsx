import React, { useState } from 'react';
import "./Register.css";
import Header from '../Header/Header';

const Register = () => {
  const [form, setForm] = useState({
    userName: "",
    firstName: "",
    lastName: "",
    email: "",
    password: "",
  });

  const fields = [
    { name: "userName", label: "Username", type: "text" },
    { name: "firstName", label: "First Name", type: "text" },
    { name: "lastName", label: "Last Name", type: "text" },
    { name: "email", label: "Email", type: "email" },
    { name: "password", label: "Password", type: "password" },
  ];

  const register = async (e) => {
    e.preventDefault();
    const res = await fetch(window.location.origin + "/djangoapp/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    const json = await res.json();
    if (json.status === "Authenticated") {
      sessionStorage.setItem("username", json.userName);
      sessionStorage.setItem("firstname", form.firstName);
      sessionStorage.setItem("lastname", form.lastName);
      window.location.href = window.location.origin;
    } else if (json.error === "Already Registered") {
      alert("A user with that username is already registered.");
    } else {
      alert("The user could not be registered.");
    }
  };

  return (
    <div>
      <Header />
      <div className="register_container">
        <span className="header">Sign Up</span>
        <form onSubmit={register}>
          <div className="inputs">
            {fields.map((field) => (
              <div className="input" key={field.name}>
                <input
                  type={field.type}
                  name={field.name}
                  placeholder={field.label}
                  aria-label={field.label}
                  className="input_field"
                  required
                  onChange={(e) =>
                    setForm({ ...form, [field.name]: e.target.value })}
                />
              </div>
            ))}
          </div>
          <div className="submit_panel">
            <input className="submit" type="submit" value="Register" />
          </div>
        </form>
      </div>
    </div>
  );
};

export default Register;
