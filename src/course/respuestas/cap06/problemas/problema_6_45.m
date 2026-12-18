function problema_6_45()
  % Problema 6.45 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor con tensión en diente de sierra.
  % Figura 6.68 sobre 10 mH con i(0) = 0: i = (1/L) int_0^t v por tramos.
  L = 10e-3;                         % H
  a = 5 / 2 / L;                     % A/s^2, coeficiente de t^2
  b = 10 / L;                        % A/s, coeficiente de t en el segundo tramo
  c = a * 1^2 - (a * 1^2 - b * 1);   % A
  final = a * 2^2 - b * 2 + c;       % A en t = 2 s
  printf('i(t) = %s A\n', sprintf('$%gt^2$ en 0 < t < 1; $%gt^2-%gt+%g$ en 1 < t < 2; %g en t > 2', a, a, b, c, final));
end
