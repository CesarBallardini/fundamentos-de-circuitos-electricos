function problema_11_62()
  % Problema 11.62 (Alexander y Sadiku, 3.ª ed., sección 11.7): tensión de la fuente de una línea con dos cargas.
  % De la carga a la fuente: I2 = (S2/V2)*, V1 = V2 + I2 Z2, I1 = (S1/V1)*, Vs = V1 + (I1 + I2) Z1.
  V2 = 120;                                    % V rms, referencia
  S1 = complex(10, 10 * tan(acos(0.9)));       % atrasada
  S2 = complex(15, -15 * tan(acos(0.8)));      % adelantada
  I2 = conj(S2 / V2);
  V1 = V2 + I2 * (0.3 + 0.15i);
  I1 = conj(S1 / V1);
  Vs = V1 + (I1 + I2) * (0.2 + 0.04i);
  printf('Vs rms = %.6g%+.6gj V\n', real(Vs), imag(Vs));
end
