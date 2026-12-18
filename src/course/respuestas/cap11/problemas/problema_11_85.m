function problema_11_85()
  % Problema 11.85 (Alexander y Sadiku, 3.ª ed., sección 11.9): sistema monofásico de tres hilos.
  % Línea 1 a +120 V y línea 2 a −120 V; corrientes por la ley de Ohm, hacia las cargas en los tres hilos;
  % S = suma de lo que absorben las cargas.
  V1 = 120; V2 = -120;                         % V rms de cada línea respecto del neutro
  Z_lampara = 10; Z_estufa = 30;
  Z_heladera = 10 + 1i * 2 * pi * 60 * 15e-3;
  I_lampara = V1 / Z_lampara;                  % de la línea 1 al neutro
  I_heladera = (0 - V2) / Z_heladera;          % del neutro a la línea 2
  I_estufa = (V1 - V2) / Z_estufa;             % de la línea 1 a la línea 2
  I1 = complex(I_lampara + I_estufa);
  I2 = -(I_heladera + I_estufa);
  S = V1^2 / Z_lampara + V2^2 / conj(Z_heladera) + (V1 - V2)^2 / Z_estufa;
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) I1 rms = %.6g%+.6gj A\n', real(I1), imag(I1));
  printf('a) I2 rms = %.6g%+.6gj A\n', real(I2), imag(I2));
  printf('a) In rms = %.6g%+.6gj A\n', real(-(I1 + I2)), imag(-(I1 + I2)));
  printf('b) S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('c) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
