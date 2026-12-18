function ejemplo_10_4()
  % Ejemplo 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3, pp. 419–420): superlazo en ca.
  % Superlazo: el sistema (10.4.7a) del libro, incógnitas [I1; I2; I3; I4]; Vo = -j2 (I1 - I2). La suma de
  % las potencias complejas absorbidas es cero.
  % Respuesta del libro: I1 = 3.618∠274.5° A, Vo = 9.756∠222.32° V (con I1 redondeado; su resultado con
  % MATLAB, −7.2138 − j6.5655 V, es el exacto: 9.754∠222.31° V).
  A = [8 - 2i,  2i,  -8,       0;             % lazo 1
       0,       1,    0,       0;             % lazo 2: I2 = -3
       -8,     -5i,   8 - 4i,  6 + 5i;        % superlazo 3-4
       0,       0,   -1,       1];            % fuente de 4 A: I4 - I3 = 4
  x = A \ [10; -3; 0; 4];
  I1 = x(1); I2 = x(2); I3 = x(3); I4 = x(4);
  Vo = -2i*(I1 - I2);
  % Tensiones de nodo: ML (fuente de 10 V y 8 Ω), MM = Vo, MR (j5 Ω, 6 Ω y fuente de 3 A), T (arriba).
  vML = 10; vMM = Vo;
  vMR = vMM - 5i*(I2 - I4);
  vT = vML + 4i*I3;
  % Potencia compleja absorbida, S = V I* / 2: -j4 Ω, 8 Ω, -j2 Ω, j5 Ω, 6 Ω, 10 V, 4 A, 3 A.
  S = [-4i*abs(I3)^2, 8*abs(I1 - I3)^2, -2i*abs(I1 - I2)^2, 5i*abs(I2 - I4)^2, 6*abs(I4)^2, ...
       vML*conj(-I1), (vMM - vT)*conj(4), (0 - vMR)*conj(3)] / 2;
  suma = sum(S);
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gj VA\n', partes(suma));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
