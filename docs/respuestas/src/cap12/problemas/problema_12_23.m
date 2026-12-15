function problema_12_23()
  % Problema 12.23 (Alexander y Sadiku, 3.ª ed., sección 12.5): delta de 25∠60° Ω medida con dos wattímetros.
  % IAB = VAB/Z...; Ia = IAB - ICA, Ic = ICA - IBC; W1 = Re(VAB conj(Ia)), W2 = Re(VCB conj(Ic)).
  vl = fasor(202, [0 -120 120]);              % VAB, VBC, VCA
  ifase = vl / fasor(25, 60);
  ia = ifase(1) - ifase(3); ic = ifase(3) - ifase(2);
  w1 = real(vl(1) * conj(ia)); w2 = real(-vl(2) * conj(ic));
  if abs(w1) < 1e-9 * max(1, abs(w2)), w1 = 0; end   % cero salvo el redondeo
  printf('a) IL = %.6g A\n', abs(ia));
  printf('b) W1 (línea A) = %.6g W\n', w1);
  printf('b) W2 (línea C) = %.6g W\n', w2);
  printf('b) P = %.6g W\n', w1 + w2);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
