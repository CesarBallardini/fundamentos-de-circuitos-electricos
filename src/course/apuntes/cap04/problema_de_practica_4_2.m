function problema_de_practica_4_2()
  % Problema de práctica 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 130): salida supuesta y escala.
  % Con Vo = 1 V se recorre la figura 4.5 hacia la fuente y se escala por 10 V / vs.
  % Respuesta del libro: Vo = 4 V.
  vo_supuesta = 1;
  i = vo_supuesta / 8;          % por los resistores de 8 Ω y de 12 Ω
  vs = vo_supuesta + 12 * i;    % la fuente que daría Vo = 1 V
  printf('vs con Vo de 1 V = %.6g V\n', vs);
  printf('Vo = %.6g V\n', 10 / vs * vo_supuesta);
end
