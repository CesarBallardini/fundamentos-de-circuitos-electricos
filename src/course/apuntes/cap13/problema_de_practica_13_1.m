function problema_de_practica_13_1()
  % Problema de práctica 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 562): tensión con dos lazos acoplados.
  % Ecuaciones de lazo: (4 + j8) I1 + j I2 = j6 y j I1 + (10 + j5) I2 = 0; Vo = 10 I2.
  % Respuesta del libro: Vo = 0.6/-90° V.
  Z = [4 + 8j, 1j;        % lazo 1: 4 ohm, j8 ohm y la mutua
       1j,     10 + 5j];  % lazo 2: j5 ohm, 10 ohm y la mutua
  Vs = 6j;
  I = Z \ [Vs; 0];
  printf('I1 = %.6g%+.6gj A\n', partes(I(1)));
  printf('I2 = %.6g%+.6gj A\n', partes(I(2)));
  printf('Vo = %.6g%+.6gj V\n', partes(10 * I(2)));
  printf('P fuente = %.6g W\n', real(Vs * conj(I(1))));
  printf('P resistores = %.6g W\n', 4 * abs(I(1))^2 + 10 * abs(I(2))^2);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
