function ejemplo_10_3()
  % Ejemplo 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3, pp. 417–418): análisis de lazo en ca.
  % Corrientes de lazo [I1; I2; I3] en sentido horario; Io = -I2. La suma de las potencias complejas
  % absorbidas es cero.
  % Respuesta del libro: I2 = 6.12∠−35.22° A, Io = 6.12∠144.78° A.
  e = 20i;                                    % 20∠90° V
  Z = [8 + 8i,  2i,      -10i;                % lazo 1
       2i,      4 - 4i,   2i;                 % lazo 2
       0,       0,        1];                 % lazo 3: I3 = 5
  x = Z \ [0; -e; 5];
  I1 = x(1); I2 = x(2); I3 = x(3);
  % Tensiones de nodo: E entre los dos -j2 Ω, A arriba a la izquierda, B entre la fuente de 5 A y el 8 Ω.
  vE = -2i*(I1 - I2);
  vA = vE + (-2i)*(I3 - I2);
  vB = vE + 10i*(I1 - I3);
  % Potencia compleja absorbida, S = V I* / 2: 8 Ω, j10 Ω, los dos -j2 Ω, 4 Ω, fuente de tensión, fuente de 5 A.
  S = [8*abs(I1)^2, 10i*abs(I1 - I3)^2, -2i*abs(I1 - I2)^2, -2i*abs(I3 - I2)^2, 4*abs(I2)^2, ...
       e*conj(I2), (vB - vA)*conj(5)] / 2;
  suma = sum(S);
  printf('I2 = %.6g%+.6gi A\n', partes(I2));
  printf('Io = %.6g%+.6gi A\n', partes(-I2));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gi VA\n', partes(suma));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
