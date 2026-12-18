function problema_12_73()
  % Problema 12.73 (Alexander y Sadiku, 3.ª ed., sección 12.10): dos fuentes contra una línea común y una delta.
  % It = Vt/Z + (Vt - Vb)/Z, Ib = Vb/Z + (Vb - Vt)/Z; W = Re(V conj(I)).
  z = 10 + 30j;
  vt = fasor(240, -60); vb = fasor(240, -120);
  it = vt / z + (vt - vb) / z; ib = vb / z + (vb - vt) / z;
  w1 = real(vt * conj(it)); w2 = real(vb * conj(ib));
  printf('W1 = %.6g W\n', w1);
  printf('W2 = %.6g W\n', w2);
  printf('P = %.6g W\n', w1 + w2);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
