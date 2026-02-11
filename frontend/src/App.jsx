import React, { useState, useRef } from 'react';
import Layout from './components/Layout';
import AppRoutes from './routes';

function App() {
  return (
    <Layout>
      <AppRoutes />
    </Layout>
  );
}

export default App;
