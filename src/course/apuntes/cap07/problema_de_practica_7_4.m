function problema_de_practica_7_4()
  % Problema de práctica 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 264): la fuente de corriente se desconecta.
  % Figura 7.18: 5 A por un interruptor al nodo t; 8 Ω de t a tierra, 12 Ω de t a m; 5 Ω y 2 H (i) de m a tierra.
  % Respuesta del libro: i = 2e^(−2t) A, t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 2;
  i0 = 5 * 8 / (8 + 12);   % divisor de corriente entre 8 Ω y 12 Ω
  R_Th = par([5, 12 + 8]);
  tau = L / R_Th;
  printf('i(0) = %.6g A\n', i0);
  printf('R_Th = %.6g Ω\n', R_Th);
  printf('τ = %.6g s\n', tau);
  printf('i(1 s) = %.6g A\n', i0 * exp(-1 / tau));
end
