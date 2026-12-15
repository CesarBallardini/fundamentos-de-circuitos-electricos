function ejemplo_7_4()
  % Ejemplo 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 263): inductor que se descarga al abrir un interruptor.
  % 40 V, 2 Ω e interruptor que se abre; 12 Ω a tierra; 4 Ω hasta el nodo con 16 Ω y 2 H (i).
  % Respuesta del libro: i(t) = 6e^(−4t) A (i(0) = 6 A, τ = 0.25 s).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 2;
  i_fuente = 40 / (2 + par([4, 12]));   % inductor en cortocircuito
  i0 = i_fuente * 12 / (12 + 4);        % divisor de corriente
  tau = L / par([12 + 4, 16]);
  printf('i(0) = %.6g A\n', i0);
  printf('τ = %.6g s\n', tau);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, 1 / tau));
end
