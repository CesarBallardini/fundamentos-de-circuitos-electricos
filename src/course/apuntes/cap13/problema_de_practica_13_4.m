function problema_de_practica_13_4()
  % Problema de práctica 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 571): impedancia de entrada.
  % Zent = 4 + j8 + (wM)^2 / Z22, con Z22 = j10 - j6 + 6 + j4; comprobación por lazos y con la potencia.
  % Respuesta del libro: Zent = 8.58/58.05° ohm, I = 1.165/-58.05° A.
  Vs = 10; wM = 3;
  Z22 = 10j - 6j + 6 + 4j;
  ZR = wM^2 / Z22;
  Zent = 4 + 8j + ZR;
  If = Vs / Zent;
  Z = [4 + 8j,  1i * wM;   % I1 e I2 entran por los puntos: +jwM
       1i * wM, Z22];
  I = Z \ [Vs; 0];
  printf('Z22 = %.6g%+.6gj Ω\n', partes(Z22));
  printf('ZR = %.6g%+.6gj Ω\n', partes(ZR));
  printf('Zent = %.6g%+.6gj Ω\n', partes(Zent));
  printf('I = %.6g%+.6gj A\n', partes(If));
  printf('I1 por lazos = %.6g%+.6gj A\n', partes(I(1)));
  printf('I2 por lazos = %.6g%+.6gj A\n', partes(I(2)));
  printf('P fuente = %.6g W\n', real(Vs * conj(If)));
  printf('P resistores = %.6g W\n', 4 * abs(I(1))^2 + 6 * abs(I(2))^2);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
