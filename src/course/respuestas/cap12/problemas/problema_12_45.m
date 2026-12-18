function problema_12_45()
  % Problema 12.45 (Alexander y Sadiku, 3.ª ed., sección 12.7): tensión en el generador de una carga de 450 kW.
  % IL = P/(sqrt(3) VL fp); Van = VAN + Ia (0.5 + j2); VL = sqrt(3) |Van|.
  vcarga = 440 / sqrt(3);
  il = 450e3 / (sqrt(3) * 440 * 0.708);
  vs = vcarga + fasor(il, -acos(0.708) * 180 / pi) * (0.5 + 2j);
  printf('IL = %.6g A\n', il);
  printf('VL generador = %.6g V\n', sqrt(3) * abs(vs));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
