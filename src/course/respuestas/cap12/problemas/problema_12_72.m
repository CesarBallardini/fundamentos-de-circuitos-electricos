function problema_12_72()
  % Problema 12.72 (Alexander y Sadiku, 3.ª ed., sección 12.10): la delta del problema 12.11 con dos wattímetros.
  % Vab = sqrt(3) Van a 30°; IAB = Vab/Z...; W1 = Re(Vab conj(Ia)), W2 = Re(Vcb conj(Ic)).
  vl = 120 * fasor(sqrt(3), 30) * fasor(1, [0 -120 120]);   % Vab, Vbc, Vca
  ifase = vl / (2 - 3j);
  w1 = real(vl(1) * conj(ifase(1) - ifase(3)));
  w2 = real(-vl(2) * conj(ifase(3) - ifase(2)));
  printf('W1 = %.6g W\n', w1);
  printf('W2 = %.6g W\n', w2);
  printf('P = %.6g W\n', w1 + w2);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
