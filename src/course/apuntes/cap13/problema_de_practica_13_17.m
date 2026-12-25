function problema_de_practica_13_17()
  % Problema de práctica 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 596): otra carga para el ejemplo 13.17.
  % S = 12·60 + 350 + 4500 W, Ip = S/2400; amperes-vuelta de las dos mitades (36 vueltas) y del primario (720).
  % Respuesta del libro: a) 5.57 kW, b) Ip = 2.321 A.
  Vp = 2400; Vm = 120;
  Plamp = 12 * 60; Ptv = 350; Paire = 4500;
  S = Plamp + Ptv + Paire;
  Ip = S / Vp;
  Iaire = Paire / (2 * Vm);
  mtv = Ptv / Vm + Iaire;
  mlamp = Plamp / Vm + Iaire;
  printf('P total = %.6g kW\n', S / 1000);
  printf('Ip = %.6g A\n', Ip);
  printf('I mitad del televisor = %.6g A\n', mtv);
  printf('I mitad de las lámparas = %.6g A\n', mlamp);
  printf('I conductor central = %.6g A\n', mlamp - mtv);
  printf('amperes-vuelta del secundario = %.6g\n', 36 * (mtv + mlamp));
  printf('amperes-vuelta del primario = %.6g\n', 720 * Ip);
end
