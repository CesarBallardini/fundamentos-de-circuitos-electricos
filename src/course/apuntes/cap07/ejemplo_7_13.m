function ejemplo_7_13()
  % Ejemplo 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.6, pp. 283–284): dos maniobras sucesivas.
  % S1 (t = 0): 40 V y 4 Ω al nodo P; S2 (t = 4 s): 10 V y 2 Ω al nodo P; de P, 6 Ω y 5 H (i).
  % Respuesta del libro: i = 4(1 − e^(−2t)) A entre 0 y 4 s, i = 2.727 + 1.273e^(−1.4667(t − 4)) A después; i(2) = 3.93 A e i(5) = 3.02 A (redondea i(4) a 4 A: con i(4) = 3.9987 A el coeficiente es 1.271).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 5;
  i_inf1 = 40 / (4 + 6); tau1 = L / (4 + 6);
  i1 = @(t) i_inf1 * (1 - exp(-t / tau1));
  i4 = i1(4);
  vP = (40 / 4 + 10 / 2) / (1 / 4 + 1 / 2 + 1 / 6);   % LCK en P, inductor en cortocircuito
  i_inf2 = vP / 6; tau2 = L / (6 + par([4, 2]));
  i2 = @(t) i_inf2 + (i4 - i_inf2) * exp(-(t - 4) / tau2);
  printf('τ1 = %.6g s\n', tau1);
  printf('i(t), 0 < t < 4 = %s A\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', i_inf1, i_inf1, 1 / tau1));
  printf('i(4) = %.6g A\n', i4);
  printf('τ2 = %.6g s\n', tau2);
  printf('i(t), t > 4 = %s A\n', sprintf('$%.4g + %.4ge^{-%.4g(t-4)}$', i_inf2, i4 - i_inf2, 1 / tau2));
  printf('i(2) = %.6g A\n', i1(2));
  printf('i(5) = %.6g A\n', i2(5));
end
