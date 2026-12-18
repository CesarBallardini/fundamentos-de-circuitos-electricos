function problema_12_74()
  % Problema 12.74 (Alexander y Sadiku, 3.ª ed., sección 12.10): dos fuentes contra una línea común y una estrella.
  % Centro de la estrella por Millman; It = (Vt - Vs)/Z, Ib = (Vb - Vs)/Z; W = Re(V conj(I)).
  z = 60 - 30j;
  vt = fasor(208, 0); vb = fasor(208, -60);
  vs = millman([vt, 0, vb], [z, z, z]);
  w1 = real(vt * conj((vt - vs) / z)); w2 = real(vb * conj((vb - vs) / z));
  printf('W1 = %.6g W\n', w1);
  printf('W2 = %.6g W\n', w2);
  printf('P = %.6g W\n', w1 + w2);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function vnn = millman(v, z)
  % Tensión VNn del neutro de una estrella sin neutro: sum(V./Z)/sum(1./Z), con V las fuentes respecto de n.
  vnn = sum(v ./ z) / sum(1 ./ z);
end
