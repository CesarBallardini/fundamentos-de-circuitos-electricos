function problema_11_54()
  % Problema 11.54 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja de cada elemento.
  % S = V I* de cada elemento (absorbida); la fuente entrega I1 + I2.
  Vs = 8 * exp(-1i * deg2rad(20));   % V rms
  ZC = complex(0, -3); ZL = 5i;      % Ω
  I1 = Vs / (ZC + 4);                % rama del capacitor y el resistor
  I2 = Vs / ZL;                      % rama del inductor
  printf('S fuente = %.6g%+.6gj VA\n', real(-Vs * conj(I1 + I2)), imag(-Vs * conj(I1 + I2)));
  printf('S −j3 Ω = %.6g%+.6gj VA\n', real(abs(I1)^2 * ZC), imag(abs(I1)^2 * ZC));
  printf('S 4 Ω = %.6g%+.6gj VA\n', real(complex(abs(I1)^2 * 4)), imag(complex(abs(I1)^2 * 4)));
  printf('S j5 Ω = %.6g%+.6gj VA\n', real(abs(I2)^2 * ZL), imag(abs(I2)^2 * ZL));
end
