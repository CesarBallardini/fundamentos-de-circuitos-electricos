function ejemplo_12_1()
  % Ejemplo 12.1 (Alexander y Sadiku, 3.ª ed., sección 12.2, p. 508): secuencia de fases de un conjunto de tensiones.
  % Ángulo que adelanta un fasor a otro: el ángulo del cociente.
  % Respuesta del libro: Van adelanta 120° a Vcn, que adelanta 120° a Vbn: secuencia acb.
  van = fasor(200, 10); vbn = fasor(200, -230); vcn = fasor(200, -110);
  a_c = angle(van / vcn) * 180 / pi;
  c_b = angle(vcn / vbn) * 180 / pi;
  if round(a_c) == 120 && round(c_b) == 120
    secuencia = 'acb';
  else
    secuencia = 'abc';
  end
  printf('Van adelanta a Vcn = %.6g °\n', a_c);
  printf('Vcn adelanta a Vbn = %.6g °\n', c_b);
  printf('secuencia = %s\n', secuencia);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
