function problema_2_62()
  % Problema 2.62 (Alexander y Sadiku, 3.ª ed., sección 2.8): consumo anual de un sistema de tres hilos.
  % p = suma de v i; W = p t; costo = W por 6 centavos el kWh (figura 2.125).
  p = 110 * 8 + 110 * 2;           % W
  W_kWh = p * 10 * 365 / 1e3;
  printf('p = %.6g W\n', p);
  printf('W = %.6g kWh\n', W_kWh);
  printf('costo anual = %.6g USD\n', W_kWh * 0.06);
end
