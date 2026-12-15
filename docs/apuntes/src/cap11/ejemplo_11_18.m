function ejemplo_11_18()
  % Ejemplo 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 488): factura con multa por factor de potencia.
  % W = P t; multa = W · (centésimas por debajo de 0.85) · 0.1 %; costo = 0.06 USD/kWh · (W + multa).
  % Respuesta del libro: W = 156 000 kWh, multa equivalente a 780 kWh, costo 9406.80 USD.
  P_kW = 300; horas = 520; fp = 0.8;
  W_kWh = P_kW * horas;
  centesimas = round((0.85 - fp) * 100);  % positivo: por debajo de 0.85 (multa)
  multa_kWh = W_kWh * centesimas * 0.1 / 100;
  printf('W = %.6g kWh\n', W_kWh);
  printf('multa = %.6g kWh\n', multa_kWh);
  printf('costo = %.6g USD\n', 0.06 * (W_kWh + multa_kWh));
end
