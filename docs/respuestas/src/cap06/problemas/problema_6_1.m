function problema_6_1()
  % Problema 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente y potencia de un capacitor.
  % v = 2t exp(-3t) V en 5 F: i = C dv/dt = 10(1 - 3t) exp(-3t) A y p = v i.
  C = 5;        % F
  a = C * 2;    % coeficiente de i
  b = 2 * a;    % coeficiente de p = v i
  printf('i(t) = %s A\n', sprintf('$%g(1-3t)e^{-3t}$', a));
  printf('p(t) = %s W\n', sprintf('$%gt(1-3t)e^{-6t}$', b));
end
