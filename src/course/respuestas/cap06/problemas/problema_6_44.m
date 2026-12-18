function problema_6_44()
  % Problema 6.44 (Alexander y Sadiku, 3.ª ed., sección 6.4): un inductor en paralelo con un resistor.
  % i = 50 exp(-400t) mA en 100 mH || 2 kOhm: vL = L di/dt = vR; w(0) = L i(0)^2/2.
  L = 100e-3;               % H
  a = L * 50e-3 * -400;     % V, coeficiente de exp(-400t) en vL
  printf('a) vL(t) = %s V\n', sprintf('$%ge^{-400t}$', a));
  printf('b) vR(t) = %s V\n', sprintf('$%ge^{-400t}$', a));
  printf('c) ¿vR + vL = 0? = %s\n', sprintf('no: vale %se^(−400t) V; lo que se anula es vL − vR (LTK en el lazo)', numero(2 * a)));
  printf('d) w(0) = %.6g µJ\n', 0.5 * L * 0.050^2 * 1e6);
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end
