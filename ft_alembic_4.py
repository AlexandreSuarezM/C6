# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_alembic_4.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/14 11:41:25 by asuarez           #+#    #+#              #
#    Updated: 2026/12/14 11:58:46 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'create air dont expose earth'
'import alchemy runs the init.py'
'imports ae necesari for overlaping name functions '
# C: you mark what to HIDE (static), everything else is visible. T
# the compiler enforces it.
# Python: you mark what to SHOW (__init__), 
# everything else is still reachable. Nothing enforces it.
import alchemy

alchemy.create_air()