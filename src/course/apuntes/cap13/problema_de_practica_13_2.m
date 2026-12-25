function problema_de_practica_13_2()
  % Problema de práctica 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 563): una bobina en la rama común.
  % Ecuaciones de lazo: (5 + j2) I1 - j3 I2 = 12/60° y -j3 I1 + j2 I2 = 0.
  % Respuesta del libro: I1 = 2.15/86.56° A, I2 = 3.23/86.56° A.
  Z = [5 + 2j, -3j;   % lazo 1: 5 ohm, j2 ohm, j6 ohm y las dos mutuas
       -3j,     2j];  % lazo 2: j6 ohm, -j4 ohm y la mutua
  Vs = 12 * exp(1i * deg2rad(60));
  I = Z \ [Vs; 0];
  printf('I1 = %.6g%+.6gj A\n', partes(I(1)));
  printf('I2 = %.6g%+.6gj A\n', partes(I(2)));
  printf('P fuente = %.6g W\n', real(Vs * conj(I(1))));
  printf('P 5 Ω = %.6g W\n', 5 * abs(I(1))^2);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
