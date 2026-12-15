function problema_12_30()
  % Problema 12.30 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una estrella de cuatro hilos de 30∠45° Ω.
  % S = 3 Vp^2/conj(Z), con Vp = 208/sqrt(3); P = Re(S).
  vp = 208 / sqrt(3);
  printf('P = %.6g W\n', real(3 * vp^2 / conj(fasor(30, 45))));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
