import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [transactions, setTransactions] = useState([]);
  const [summary, setSummary] = useState({ total_income: 0, total_expenses: 0, balance: 0 });
  const [formData, setFormData] = useState({
    description: '',
    amount: '',
    category: '',
    transaction_type: 'expense',
    transaction_date: new Date().toISOString().split('T')[0]
  });

  useEffect(() => {
    fetchTransactions();
    fetchSummary();
  }, []);

  const fetchTransactions = async () => {
    try {
      const response = await axios.get(`${API_URL}/transactions`);
      setTransactions(response.data);
    } catch (error) {
      console.error('Error fetching transactions:', error);
    }
  };

  const fetchSummary = async () => {
    try {
      const response = await axios.get(`${API_URL}/summary`);
      setSummary(response.data);
    } catch (error) {
      console.error('Error fetching summary:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post(`${API_URL}/transactions`, {
        ...formData,
        amount: parseFloat(formData.amount)
      });
      setFormData({
        description: '',
        amount: '',
        category: '',
        transaction_type: 'expense',
        transaction_date: new Date().toISOString().split('T')[0]
      });
      fetchTransactions();
      fetchSummary();
    } catch (error) {
      console.error('Error creating transaction:', error);
      alert('Failed to create transaction');
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this transaction?')) {
      try {
        await axios.delete(`${API_URL}/transactions/${id}`);
        fetchTransactions();
        fetchSummary();
      } catch (error) {
        console.error('Error deleting transaction:', error);
        alert('Failed to delete transaction');
      }
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Personal Budget Tracker</h1>
      </header>

      <div className="container">
        <div className="summary-cards">
          <div className="card income">
            <h3>Total Income</h3>
            <p className="amount">${summary.total_income.toFixed(2)}</p>
          </div>
          <div className="card expense">
            <h3>Total Expenses</h3>
            <p className="amount">${summary.total_expenses.toFixed(2)}</p>
          </div>
          <div className="card balance">
            <h3>Balance</h3>
            <p className="amount">${summary.balance.toFixed(2)}</p>
          </div>
        </div>

        <div className="form-section">
          <h2>Add Transaction</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-row">
              <input
                type="text"
                name="description"
                placeholder="Description"
                value={formData.description}
                onChange={handleChange}
                required
              />
              <input
                type="number"
                name="amount"
                placeholder="Amount"
                value={formData.amount}
                onChange={handleChange}
                step="0.01"
                required
              />
            </div>
            <div className="form-row">
              <input
                type="text"
                name="category"
                placeholder="Category (e.g., Food, Salary)"
                value={formData.category}
                onChange={handleChange}
                required
              />
              <select
                name="transaction_type"
                value={formData.transaction_type}
                onChange={handleChange}
              >
                <option value="expense">Expense</option>
                <option value="income">Income</option>
              </select>
              <input
                type="date"
                name="transaction_date"
                value={formData.transaction_date}
                onChange={handleChange}
                required
              />
            </div>
            <button type="submit" className="btn-submit">Add Transaction</button>
          </form>
        </div>

        <div className="transactions-section">
          <h2>Recent Transactions</h2>
          <div className="transactions-list">
            {transactions.length === 0 ? (
              <p className="no-transactions">No transactions yet. Add your first one above!</p>
            ) : (
              transactions.map((transaction) => (
                <div key={transaction.id} className={`transaction-item ${transaction.transaction_type}`}>
                  <div className="transaction-info">
                    <h3>{transaction.description}</h3>
                    <p className="transaction-meta">
                      {transaction.category} • {new Date(transaction.transaction_date).toLocaleDateString()}
                    </p>
                  </div>
                  <div className="transaction-amount">
                    <span className={transaction.transaction_type}>
                      {transaction.transaction_type === 'income' ? '+' : '-'}${transaction.amount.toFixed(2)}
                    </span>
                    <button onClick={() => handleDelete(transaction.id)} className="btn-delete">×</button>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
