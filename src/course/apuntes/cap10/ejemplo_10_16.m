function ejemplo_10_16()
  % Ejemplo 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 440): oscilador de Wien de 100 kHz.
  % RC para fo = 100 kHz, C con R = 10 kΩ y Rf = 2 Rg; la red de Wien en fo.
  % Respuesta del libro: RC = 1.59 µs, C = 159 pF, Rf = 20 kΩ, Rg = 10 kΩ.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  fo = 100e3;                                 % Hz
  RC = 1 / (2*pi*fo);
  R = 10e3;
  C = RC / R;
  Rg = 10;                                    % kΩ
  Rf = 2 * Rg;                                % ganancia 1 + Rf/Rg = 3
  w = 2*pi*fo;
  Zs = R + 1/(1i*w*C);                        % R1 y C1 en serie
  Zp = par(R, 1/(1i*w*C));                    % R2 y C2 en paralelo
  V2 = real(Zp / (Zs + Zp));                  % en fo la parte imaginaria se anula
  printf('RC = %.6g µs\n', RC*1e6);
  printf('C = %.6g pF\n', C*1e12);
  printf('Rf = %.6g kΩ\n', Rf);
  printf('Rg = %.6g kΩ\n', Rg);
  printf('V2/Vo en fo = %.6g\n', V2);
end
