function problema_11_3()
  % Problema 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de un RC en paralelo.
  % Z = R || (1/jωC); I = V/Z; P = ½Re(V I*).
  Vm = 40; omega = 2000;   % V (pico), rad/s
  R = 60; C = 90e-6;       % Ω, F
  Z = 1 / (1 / R + 1i * omega * C);
  I = Vm / Z;
  printf('P = %.6g W\n', 0.5 * real(Vm * conj(I)));
end
