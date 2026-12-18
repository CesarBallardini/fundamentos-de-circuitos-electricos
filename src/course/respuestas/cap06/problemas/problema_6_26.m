function problema_6_26()
  % Problema 6.26 (Alexander y Sadiku, 3.ª ed., sección 6.3): tres capacitores en paralelo sobre 150 V.
  % 5, 10 y 20 µF en paralelo con 150 V: C total = suma, q = C v y w = C total v^2/2.
  C = [5e-6 10e-6 20e-6];   % F
  total = sum(C);
  q = C * 150 * 1e3;        % mC
  printf('a) C total = %.6g µF\n', total * 1e6);
  printf('b) q 5 µF = %.6g mC\n', q(1));
  printf('b) q 10 µF = %.6g mC\n', q(2));
  printf('b) q 20 µF = %.6g mC\n', q(3));
  printf('c) w = %.6g J\n', 0.5 * total * 150^2);
end
