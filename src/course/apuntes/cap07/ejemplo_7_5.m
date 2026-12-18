function ejemplo_7_5()
  % Ejemplo 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.3, pp. 264–265): variables que saltan y variables que no.
  % 10 V y 2 Ω al nodo a (interruptor a tierra que se cierra); 3 Ω (vo) de a a b; 6 Ω (io) y 2 H (i) en b.
  % Respuesta del libro: i(t) = 2e^(−t) A, vo(t) = 4e^(−t) V, io(t) = −(2/3)e^(−t) A para t > 0; antes, i = 2 A, vo = 6 V, io = 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 2;
  i0 = 10 / (2 + 3);              % antes: inductor en cortocircuito
  vo_antes = 3 * i0; io_antes = 0;
  tau = L / par([3, 6]);
  vb0 = -par([3, 6]) * i0;        % tensión del inductor en 0+
  vo0 = -vb0; io0 = vb0 / 6;
  k = 1 / tau;
  fmt = @(a) strrep(sprintf('$%.4ge^{-%.4gt}$', a, k), 'e^{-1t}', 'e^{-t}');
  printf('i(0) = %.6g A\n', i0);
  printf('vo(0−) = %.6g V\n', vo_antes);
  printf('io(0−) = %.6g A\n', io_antes);
  printf('τ = %.6g s\n', tau);
  printf('i(t) = %s A\n', fmt(i0));
  printf('vo(t) = %s V\n', fmt(vo0));
  printf('io(t) = %s A\n', fmt(io0));
  printf('vo(0+) = %.6g V\n', vo0);
  printf('io(0+) = %.6g A\n', io0);
end
