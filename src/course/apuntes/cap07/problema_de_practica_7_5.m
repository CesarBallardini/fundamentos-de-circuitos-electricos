function problema_de_practica_7_5()
  % Problema de práctica 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 265): se abre la fuente de corriente.
  % Figura 7.22: 6 A al nodo a por un interruptor; 4 Ω (io) de a a tierra; 3 Ω ∥ 1 H (i) de a a b; 2 Ω (vo) de b.
  % Respuesta del libro: i = 4 A, io = 2 A, vo = 8 V para t < 0; i = 4e^(−2t) A, io = −(4/3)e^(−2t) A, vo = (8/3)e^(−2t) V para t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 1;
  i0 = 6 * 4 / (4 + 2);
  R_Th = par([3, 2 + 4]);
  tau = L / R_Th;
  i_serie = i0 * 3 / (3 + 6);   % parte de i que vuelve por 2 Ω y 4 Ω
  printf('i(0−) = %.6g A\n', i0);
  printf('io(0−) = %.6g A\n', 6 - i0);
  printf('vo(0−) = %.6g V\n', 2 * i0);
  printf('τ = %.6g s\n', tau);
  printf('io(0+) = %.6g A\n', -i_serie);
  printf('vo(0+) = %.6g V\n', 2 * i_serie);
  printf('i(1 s) = %.6g A\n', i0 * exp(-1 / tau));
end
