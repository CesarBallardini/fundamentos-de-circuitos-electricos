function ejemplo_7_21()
  % Ejemplo 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.9, pp. 297–298): tiempo de retardo de un relevador.
  % Respuesta del libro: td = 0.1962 ms (i(∞) = 80 mA, τ = 0.2 ms).
  R = 150; L = 30e-3; Vs = 12; i_d = 50e-3;
  i_inf = Vs / R;
  tau = L / R;
  t_d = tau * log(i_inf / (i_inf - i_d));
  printf('i(∞) = %.6g mA\n', i_inf * 1e3);
  printf('τ = %.6g ms\n', tau * 1e3);
  printf('td = %.6g ms\n', t_d * 1e3);
end
