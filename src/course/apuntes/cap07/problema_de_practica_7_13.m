function problema_de_practica_7_13()
  % Problema de práctica 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 284): dos interruptores.
  % Figura 7.54: 6 A ∥ 15 Ω; S1 (t = 0) conecta 10 Ω, 20 Ω y 5 H (i) en serie; S2 (t = 2 s) puentea el de 20 Ω.
  % Respuesta del libro: i = 2(1 − e^(−9t)) A entre 0 y 2 s, i = 3.6 − 1.6e^(−5(t − 2)) A después; i(1) = 1.9997 A, i(3) = 3.589 A.
  L = 5; I_N = 6; R_N = 15;
  i_inf1 = I_N * R_N / (R_N + 30); tau1 = L / (R_N + 30);
  i1 = @(t) i_inf1 * (1 - exp(-t / tau1));
  i2s = i1(2);
  i_inf2 = I_N * R_N / (R_N + 10); tau2 = L / (R_N + 10);
  i2 = @(t) i_inf2 + (i2s - i_inf2) * exp(-(t - 2) / tau2);
  printf('τ1 = %.6g s\n', tau1);
  printf('i(1 s) = %.6g A\n', i1(1));
  printf('i(2 s) = %.6g A\n', i2s);
  printf('τ2 = %.6g s\n', tau2);
  printf('i(∞) = %.6g A\n', i_inf2);
  printf('i(3 s) = %.6g A\n', i2(3));
end
