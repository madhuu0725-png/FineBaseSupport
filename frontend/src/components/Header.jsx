import React from "react";
export default function Header({ onReset }) {
  return (
    <header className="header">
      <div>
        <div className="brand">FinBase Support</div>
        <div className="status"><span /> Online</div>
      </div>
      <button className="reset-button" type="button" onClick={onReset}>
        New chat
      </button>
    </header>
  );
}
