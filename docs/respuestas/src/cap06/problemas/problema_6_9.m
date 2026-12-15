function problema_6_9()
  % Problema 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión y potencia de un capacitor en t = 2 s.
  % i = 6(1 - exp(-t)) A en 0.5 F descargado: v = (1/C) int_0^t i y p = v i en t = 2 s.
  C = 0.5;                            % F
  i = @(t) 6 * (1 - exp(-t));         % A
  v2 = integral(i, 0, 2) / C;
  printf('v(2 s) = %.6g V\n', v2);
  printf('p(2 s) = %.6g W\n', v2 * i(2));
end
