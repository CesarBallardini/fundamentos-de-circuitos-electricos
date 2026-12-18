function ejemplo_18_6()
  % Ejemplo 18.6 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 828–829): inversas por fracciones parciales.
  % a) F(s) = (10s + 4)/((s + 4)(s + 2)): residuo = numerador/(derivada del denominador) en cada polo.
  % b) G = 1 + 12/(ω² + 9) y e^(−3|t|) ⇔ 6/(9 + ω²).
  % Respuesta del libro: a) (18e^(−4t) − 8e^(−2t))u(t); b) δ(t) + 2e^(−3|t|).
  num = [10 4]; den = [1 6 8];   % a) F(s) = (10s + 4)/(s² + 6s + 8)
  polos = sort(real(roots(den)));   % −4 y −2
  k = polyval(num, polos) ./ polyval(polyder(den), polos);
  A = k(1); B = k(2);
  resto = 21 - 9;   % b) (ω² + 21)/(ω² + 9) = 1 + 12/(ω² + 9)
  a = 3;            % 1/s: 2a/(a² + ω²) con a² = 9
  amplitud = resto / (2 * a);
  printf('a) A (polo en s = −4) = %.6g\n', A);
  printf('a) B (polo en s = −2) = %.6g\n', B);
  printf('a) f(t) = %s\n', sprintf('(%.6ge^(−4t) − %.6ge^(−2t)) u(t)', A, -B));
  printf('b) amplitud de e^(−3|t|) = %.6g\n', amplitud);
  printf('b) g(t) = %s\n', sprintf('δ(t) + %.6ge^(−3|t|)', amplitud));
end
