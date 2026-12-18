function ejemplo_7_19()
  % Ejemplo 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 294): circuito de retraso con una lámpara de neón.
  % Respuesta del libro: a) τ entre 0.15 s y 0.4 s; b) t0 = 0.4046 s.
  R1 = 1.5e6; C = 0.1e-6;
  tau_min = (R1 + 0) * C;
  tau_max = (R1 + 2.5e6) * C;
  t0 = tau_max * log(110 / (110 - 70));
  printf('τ mínimo = %.6g s\n', tau_min);
  printf('τ máximo = %.6g s\n', tau_max);
  printf('t0 = %.6g s\n', t0);
end
