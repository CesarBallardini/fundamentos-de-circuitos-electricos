function problema_de_practica_11_18()
  % Problema de práctica 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 488): un horno de inducción.
  % W = 800 kW · 20 h · 26; crédito de 0.1 % por centésima de fp sobre 0.85; costo = 0.06 (W − crédito).
  % Respuesta del libro: USD 24 885.12.
  P = 800; horas = 20; dias = 26; fp = 0.88; precio = 0.06;   % kW, h/día, días, —, USD/kWh
  W = P * horas * dias;
  n = round((fp - 0.85) / 0.01);
  credito = W * n * 0.1 / 100;
  printf('W = %.6g kWh\n', W);
  printf('centésimas sobre 0.85 = %.6g\n', n);
  printf('crédito = %.6g kWh\n', credito);
  printf('costo = %.8g USD\n', precio * (W - credito));
  printf('costo por el otro camino = %.8g USD\n', precio * W - precio * W * n * 0.1 / 100);
end
