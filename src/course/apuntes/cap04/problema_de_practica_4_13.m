function problema_de_practica_4_13()
  % Problema de práctica 4.13 (Alexander y Sadiku, 3.ª ed., sección 4.8, p. 152): máxima transferencia de potencia.
  % LCK en m (figura 4.52) con vx = 9 − vm: abierta da VTh = vm; en corto, isc = vm/4.
  % Respuesta del libro: RL = 4.22 Ω, p máx = 2.901 W.
  v_th = (4.5 + 27) / (0.5 + 1 + 3);
  vm_cc = (4.5 + 27) / (0.5 + 1 + 3 + 1/4);
  r_th = v_th / (vm_cc / 4);
  printf('VTh = %.6g V\n', v_th);
  printf('RTh = %.6g Ω\n', r_th);
  printf('RL = %.6g Ω\n', r_th);
  printf('p máx = %.6g W\n', v_th^2 / (4 * r_th));
end
